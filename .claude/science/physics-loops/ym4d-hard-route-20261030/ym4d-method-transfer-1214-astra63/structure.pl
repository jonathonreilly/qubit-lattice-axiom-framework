use strict;
use warnings;
use utf8;
use open qw(:std :encoding(UTF-8));
use File::Basename qw(dirname);
my $path=dirname($0).'/..';
my $fail=0;
my $prelim=grep {$_ eq '--draft'} @ARGV;
for my $file (qw(reading.md transfer.md)) {
 open my $f,'<',"$path/$file" or die $!;
 my @lines=<$f>;
 my $src=join('',@lines);
 my @heading;
 my (@tags,@thm,@cor,@ref);
 my %names;
 my $fault=sub { my ($num,$msg)=@_; print "ERROR $file:$num $msg\n";$fail=1};
 print "$file ".scalar(@lines)." lines\n";
 if($lines[0]!~/^OpenAI .*effort persistent .*not an audit/){$fault->(1,'provenance')}
 if(!$prelim || $file eq 'reading.md') {
   if($lines[-1]!~/^RESULT: /){$fault->(scalar(@lines),'missing ending RESULT')}
 }
 my $display=0;
 for my $i(1..@lines) {
  my $x=$lines[$i-1];
  if($x=~/^(#+)\s+(.+?)\s*$/){
    my $head=$2;
    push @heading,[$i,$head];
    $fault->($i,'duplicate heading') if $names{$head}++;
    push @thm,$1 if $head=~/^Theorem (\d+)\./;
    push @cor,$1 if $head=~/^Corollary (\d+)\./;
  }
  $fault->($i,'unexpected character') if $x=~/\x{FFFD}|[\x00-\x08\x0b\x0c\x0e-\x1f]/;
  $fault->($i,'unfinished placeholder') if $x=~/TODO|FIXME|TBD|⟪/;
  while($x=~/\\tag\{(\d+)\}/g) {push @tags,$1}
  while($x=~/\\([\[\]])/g){$display+=($1 eq '[' ? 1 : -1); $fault->($i,'display math') if $display<0 || $display>1;}
  while($x=~/\b(Theorem|Corollary) (\d+)\b/g){push @ref,[$i,$1,$2]}
 }
 if ($display){$fault->(0,'unterminated display')}
 my $line=1;
 my $pos=0;
 my $math=0;
 while($src=~/\\(\[|\()(.*?)\\(\]|\))/gs){
   my ($b,$str,$e,$stop,$start)=($1,$2,$3,pos($src),$-[0]);
   $line+=substr($src,$pos,$start-$pos)=~tr/\n//;
   $pos=$start;
   $math++;
   $fault->($line,'mismatched math delimiters') unless "$b$e" eq '()' || "$b$e" eq '[]';
   $fault->($line,'nested open math') if $str=~/\\[\[\(]/;
   $str=~s/\\[\{\}]//g;
   my $bal=($str=~tr/{//)-($str=~tr/}//);
   $fault->($line,"brace imbalance $bal") if $bal;
 }
 for my $a ('\\(','\\)','\\[','\\]') {
   my $k=()=$src=~/\Q$a\E/g;
   print "math $a $k\n";
 }
 my $total_math=()=$src=~/\\[\[\]\(\)]/g;
 $fault->(0,"delimiter count $total_math vs $math") if $total_math!=2*$math;
 print "headings ".scalar(@heading)." tags ".scalar(@tags)." theorems ".scalar(@thm)." corollaries ".scalar(@cor)."\n";
 for my $r (\@tags,\@thm,\@cor){
   for my $j (0..$#$r){if($r->[$j]!=$j+1){$fault->(0,"sequence expected ".($j+1)." got $r->[$j]");last}}
 }
 if($file eq "transfer.md"){
  for my $r (@ref){ my ($ln,$t,$n)=@$r;
   $fault->($ln,"unknown $t $n") if $n>($t eq 'Theorem'? scalar(@thm):scalar(@cor));
  }
  for my $h(@heading){print "$h->[0]\t$h->[1]\n" if $h->[1]=~/^Theorem |^Corollary /}
 }
}
die "record problems\n" if $fail;
print "end structure checks\n";
