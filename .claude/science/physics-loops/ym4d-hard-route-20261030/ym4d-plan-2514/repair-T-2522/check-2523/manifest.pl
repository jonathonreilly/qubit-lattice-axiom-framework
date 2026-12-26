use strict;
use warnings;
use Digest::SHA qw(sha256_hex);
use FindBin;
chdir "$FindBin::Bin/.." or die "chdir: $!";
my $lane = '.claude/science/physics-loops/ym4d-hard-route-20261030';
my $pl = "$lane/ym4d-plan-2514";
my $lib = "$lane/library";
my $f = "$lib/plan-2514-T-astra63-check.md";
my $i = "$lib/plan-2514-repair-T-fable.md";
my $b = "$lane/committee-Y/BRIEF-2522.txt";
my $dir = "$pl/repair-T-2522";
sub data {
  open(my $fh,'<:raw',$_[0]) or die "$_[0]: $!";
  local $/;
  my $s = <$fh>;
  close($fh) or die "close: $!";
  return $s
}
sub block {
  my ($p,$from,$to)=@_;
  my @xs=split /\n/, data($p);
  return join "\n",@xs[$from-1..$to-1]
}
sub same {
  my ($name,$a,$b)=@_;
  print "$name ",($a eq $b ? "equal":"DIFF"),"\n";
}
for my $p ($b,$i,$f,"$lib/plan-2514-T-astra63.md","$lib/next-plan-2514-astra63.md",
 "$lib/next-plan-2514-astra63-check.md","$lane/FINISH.md","$lib/test-registry.md",
 (map {"$pl/$_.txt"} qw(C P T)), glob("$dir/lean/*"),glob("$dir/num/*"),glob("sources1/*.json"),glob("ym4d-check-2523/sources-new/*.json"),
 "ym4d-check-2523/Independent.lean",glob("ym4d-check-2523/final*.log")) {
  my $name=$p; $name=~s/^\Q$lane\E\///;
  print sha256_hex(data($p)),"  $name\n"
}
same("P",block($b,15,21),block("$pl/P.txt",1,7));
same("T",block($b,25,37),block("$pl/T.txt",1,13));
same("F",block($b,41,96),block($f,177,232));
same("run4 copy",block($i,314,337),block("$dir/lean/run4.log",1,24));
same("rerun",block($i,314,335),block("$dir/lean/rerun-lead-mini.log",2,23));
for my $key ("Repair2522","Audit2523") {
  my ($file,$log)= $key eq 'Repair2522' ? ("$dir/lean/$key.lean","$dir/lean/run4.log") :
       ("ym4d-check-2523/Independent.lean","ym4d-check-2523/final.log");
  next unless -f $log;
  my $s=data($file);
  my @decl=$s=~/^theorem (\w+)/mg;
  my @pr=$s=~/^#print axioms (\w+)/mg;
  my @ax=data($log)=~/^'\Q$key\E\.(\w+)' does not depend on any axioms$/mg;
  die "not allowed" if $s=~/\b(?:sorry|native_decide|admit)\b/;
  die "axiom declaration" if $s=~/^\s*axiom\b/m;
  die "marker" unless @decl && join("/",@decl) eq join("/",@pr) && join("/",@pr) eq join("/",@ax);
  print "$key ",scalar(@decl)," declaration/print/no-axioms matches\n";
}
