use strict;
use warnings;
use utf8;
use open qw(:std :encoding(UTF-8));
use FindBin;
chdir $FindBin::Bin or die $!;
my (@names) = qw(build.md plan.md CHECKPOINT.md);
open my $ix, '>', 'reading-index.tsv' or die $!;
print $ix "file\tline\tsection\tobject\theading\n";
open my $issues, '>', 'format-notes.log' or die $!;
my ($count,$sec,$maxTag)=(0,0,0);
my (%defs,%seen,@refs,%tags,@trefs,@srefs,%sech);
sub issue { print $issues join("\t", @_), "\n"; $count++ }
for my $file (@names) {
    open my $fh,'<',"../$file" or die $!;
    my ($i,$fence,$state,$depth,$where,$result,$inline,$display)=(0,0,'',0,0,0,0,0);
    while (my $s=<$fh>) {
        chomp $s; $i++;
        if ($s =~ /^(\x60{3}|~{3})/){$fence=!$fence; next}
        next if $fence;
        if ($s =~ /^RESULT:/){$result=$i}
        if ($file eq "build.md") {
            if ($s =~ /^## (\d+)\.\s+(.+)$/) {
                my($n,$h)=($1,$2);
                if($sec+1 != $n) {issue($file,$i,'section gap',$sec,$n)}
                $sech{$n}=$i; $sec=$n;
                print $ix "$file\t$i\t$n\tsection\t$h\n";
            }
            if($s =~ /^\*\*([^*]*?)\*\*/){
                my $h=$1;
                if($h =~ /•\s+((?:Theorem|Proposition|Lemma|Corollary|Claim|Definition)\s+\d+[a-z]?)(?=\W|$)/){
                    my $n=$1; $defs{$n}++;
                    issue($file,$i,'duplicate object',$n) if $defs{$n}>1;
                    print $ix "$file\t$i\t$sec\t$n\t$h\n";
                }
            }
            while($s =~ /\\tag\{(\d+[a-z]?)\}/g) {
                my $n=$1; $tags{$n}++;
                issue($file,$i,'duplicate tag',$n) if $tags{$n}>1;
                print $ix "$file\t$i\t$sec\t($n)\t\n";
                $maxTag=$n if $n=~/^\d+$/ && $n>$maxTag;
            }
        }
        if($file ne "CHECKPOINT.md"){
            while($s =~ /\b((?:Theorem|Proposition|Lemma|Corollary|Claim|Definition)\s+\d+[a-z]?)\b/g){push @refs,[$file,$i,$1]}
            while($s =~ /(?:^|[ \x{2013},])\((\d+[a-z]?)\)/g){push @trefs,[$file,$i,$1]}
            while($s =~ /§+(\d+)/g){push @srefs,[$file,$i,$1]}
        }
        my $j=0;
        while ($s=~ /\\(?:\\|[()[\]{}])|[{}]/g){
            my $t=$&;
            if ($t eq '\(' or $t eq '\[') {
                issue($file,$i,"nested math",$where,$state,$t) if $state ne '';
                $state=$t; $where=$i; $depth=0;
                if ($t eq '\('){$inline++}else{$display++}
            }elsif($t eq '\)' or $t eq '\]') {
                issue($file,$i,'math closed',$where,$state,$t) unless ($state eq '\(' && $t eq '\)')||($state eq '\[' && $t eq '\]');
                issue($file,$where,'math braces',$depth) if $depth;
                $state=''; $depth=0;
            }elsif ($state ne ''){
                $depth+=($t eq '{')-($t eq '}');
                if($depth<0){issue($file,$i,'underflow',$where);$depth=0}
            }
        }
    }
    issue($file,$i,"math open",$where) if $state;
    issue($file,$i,"code open") if $fence;
    print "$file lines=$i inline=$inline displays=$display RESULT=$result\n";
    close $fh or die $!;
}
for my $x (@refs){issue(@$x[0,1],'object reference',$x->[2]) unless $defs{$x->[2]}||$seen{$x->[2]}++}
for my $x (@trefs){issue(@$x[0,1],'possible equation reference',$x->[2]) unless $tags{$x->[2]}||$seen{"e$x->[2]"}++}
for my $n (1..$maxTag){issue("build.md",0,'tag gap',$n) unless $tags{$n}}
for my $x (@srefs){issue(@$x[0,1],'possible section reference',$x->[2]) unless $sech{$x->[2]}||$seen{"s$x->[2]"}++}
my $n=keys %defs;my $m=keys %tags;
print "sections=$sec named_objects=$n tags=$m observations=$count\n";
close $ix or die $!;
close $issues or die $!;
