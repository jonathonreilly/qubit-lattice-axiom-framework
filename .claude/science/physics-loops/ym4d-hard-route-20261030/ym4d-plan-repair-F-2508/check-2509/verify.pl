use strict;
use warnings;
use Digest::SHA;
sub readfile {
    my ($f) = @_;
    open my $in,'<',$f or die "$f: $!";
    local $/;
    my $s=<$in>; close $in or die $!;
    return $s;
}
my $out=readfile('astra-check.md');
die 'first line' unless $out =~ /^\*\*Expert prompt/;
die 'result' unless $out =~ /\nRESULT: [^\n]+\n\z/;
die 'number of result lines' unless (()=$out =~ /^RESULT:/mg)==1;
die 'equation mismatch' unless (()=$out =~ /\\\[/g) == (()=$out =~ /\\\]/g);
die 'inline delimiter mismatch' unless (()=$out =~ /\\\(/g) == (()=$out =~ /\\\)/g);
die 'code blocks' unless (()=$out =~ /^\x60\x60\x60/mg)%2==0;
die 'bad substitution' if $out =~ /\$\{|\x00|undefined(?! quotient)|END_OF_RECORD/;
my $w='ym4d-check-2509';
my $j=1;
for my $f ('Check2509.lean','Limits2509.lean') {
   ++$j;
   my $src=readfile("$w/$f");
   my $log=readfile("$w/lean$j.log");
   my $mem=readfile("$w/memory$j.log");
   my ($pct)=$mem=~/free percentage:\s+(\d+)%/;
   die 'memory' unless $pct>=40;
   die 'status' unless readfile("$w/status$j.log") eq "0\n";
   die 'kernel' if "$src\n$log" =~ /sorry|admit|native_decide|ofReduceBool|^axiom |error:|warning:/m;
   my @thms=$src=~/^theorem (\w+)/mg;
   my @prints=$src=~/^#print axioms (\w+)/mg;
   my @entries=$log=~/^'\w+\.(\w+)' /mg;
   die 'receipt mismatch' unless join(' ',@thms) eq join(' ',@prints) and join(' ',@thms) eq join(' ',@entries);
   die 'missing output' if index($out,$log)<0;
   print "$f ",scalar(@thms)," matched theorem names, commands, receipt lines, exit 0, $pct% free\n";
}
my $first=join '',readfile("$w/lean1.log")=~/^'Row2509[^\n]*\n/mg;
die 'failed-run receipt mismatch' if index($out,$first)<0;
die 'version not recorded' if index($out,readfile("$w/version.log"))<0;
my $n=0;
for (split /\n/,readfile("$w/sources.log")) {
    next unless /^([a-f0-9]{64})  (.*)$/;
    my ($v,$f)=($1,$2);
    die "source changed: $f" unless Digest::SHA->new(256)->addfile($f,'b')->hexdigest eq $v;
    ++$n;
}
my $lines=()=$out=~/\n/g;
print "$n recorded hashes verified\n$lines report lines, delimiters paired, first and final lines checked\n";
print Digest::SHA::sha256_hex($out),"  astra-check.md\n";
